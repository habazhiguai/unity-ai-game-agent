using NUnit.Framework;
using UnityEngine;

public class PlayerTest
{
    [Test]
    public void PlayerMovementExists()
    {
        var go = new GameObject();

        var player = go.AddComponent<GeneratedPlayer>();

        Assert.NotNull(player);
    }
}
