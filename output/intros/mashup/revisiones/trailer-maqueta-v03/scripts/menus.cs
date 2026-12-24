foreach(var nm in new[]{"Amplificador","InventarioIcono","InGame"}){var mm=AC.PlayerMenus.GetMenuWithName(nm); mm.isLocked=true; mm.TurnOff(false);} return "menus";
