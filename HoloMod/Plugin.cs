using System.Globalization;
using System.Net;
using System.Net.Sockets;
using System.Text;
using BepInEx;
using UnityEngine;

[BepInPlugin("pavel.holomap", "HoloMap", "0.2.0")]
public class Plugin : BaseUnityPlugin
{
    private readonly UdpClient udp = new UdpClient();
    private float next;
    private bool scanning;

    private void Update()
    {
        if (Time.unscaledTime < next || Camera.main == null) return;
        next = Time.unscaledTime + 0.2f;

        try
        {
            while (udp.Available > 0)
            {
                IPEndPoint from = null;
                scanning = udp.Receive(ref from)[0] == '1';
            }
        }
        catch (SocketException) { }

        Vector3 p = Camera.main.transform.position;
        CultureInfo c = CultureInfo.InvariantCulture;
        StringBuilder json = new StringBuilder();
        json.Append("{\"x\":").Append(p.x.ToString("F1", c))
            .Append(",\"y\":").Append(p.y.ToString("F1", c))
            .Append(",\"z\":").Append(p.z.ToString("F1", c))
            .Append(",\"p\":[");

        if (scanning)
        {
            string sep = "";
            for (int i = 0; i < 150; i++)
            {
                RaycastHit hit;
                if (!Physics.Raycast(p, Random.onUnitSphere, out hit, 60f, ~0, QueryTriggerInteraction.Ignore)) continue;
                if (hit.collider.attachedRigidbody != null || hit.distance < 3f) continue;
                Vector3 h = hit.point;
                json.Append(sep).Append(Mathf.RoundToInt(h.x)).Append(',')
                    .Append(Mathf.RoundToInt(h.y)).Append(',')
                    .Append(Mathf.RoundToInt(h.z));
                sep = ",";
            }
        }

        byte[] data = Encoding.UTF8.GetBytes(json.Append("]}").ToString());
        udp.Send(data, data.Length, "127.0.0.1", 5005);
    }
}