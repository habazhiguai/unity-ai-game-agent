using UnityEditor;
using UnityEngine;
using System.IO;

public class AIAgentImporter
{
    [MenuItem("AI Agent/Import Generated Scripts")]
    public static void ImportScripts()
    {
        string sourcePath = "../backend/generated";

        if (!Directory.Exists(sourcePath))
        {
            Debug.LogError("Generated folder not found.");
            return;
        }

        string[] files = Directory.GetFiles(sourcePath, "*.cs");

        foreach (string file in files)
        {
            string filename = Path.GetFileName(file);
            string target = "Assets/Scripts/" + filename;

            File.Copy(file, target, true);
        }

        AssetDatabase.Refresh();

        Debug.Log("AI scripts imported successfully.");
    }
}
