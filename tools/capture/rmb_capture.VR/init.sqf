// Photographs every vest of the mod, front and back, against a black and a white background.
// build_icons.py turns each pair into a picture with transparency. Started by capture.py.
if (!canSuspend) exitWith { _this spawn compile preprocessFileLineNumbers "init.sqf" };
waitUntil { time > 1 && !isNull findDisplay 46 };
enableEnvironment false;
showHUD false;
showCinemaBorder false;
setViewDistance 500;
player allowDamage false;
player enableSimulation false;

private _origin = [4000, 4000, 100];
private _vests = "configName _x select [0, 4] == 'rmb_' && { getNumber (_x >> 'scope') == 2 }" configClasses (configFile >> "CfgWeapons");
diag_log text format ["RMB_COUNT %1", count _vests];

// Background wall: tiles instead of one scaled object, so the camera never sees its edge
private _wall = [];
for "_x" from -2 to 2 do {
    for "_z" from -2 to 2 do {
        private _tile = createSimpleObject ["UserTexture10m_F", [0, 0, 0], true];
        _tile setPosASL (_origin vectorAdd [_x * 10, 20, _z * 10]);
        _tile setDir 0;
        _wall pushBack _tile;
    };
};

private _cam = "camera" camCreate (ASLToAGL _origin);
_cam cameraEffect ["internal", "back"];
_cam camSetFov 0.16;
_cam camCommit 0;
setApertureNew [40, 40, 40, 1];

{
    private _name = configName _x;
    private _slots = getArray (_x >> "hiddenSelections");
    private _textures = getArray (_x >> "hiddenSelectionsTextures");
    private _missing = _textures select { _x != "" && { !fileExists _x } };
    private _icon = getText (_x >> "picture");
    diag_log text format ["RMB_VEST %1|%2|%3|slots %4 textures %5|missing %6|icon %7", _name, getText (_x >> "displayName"),
        getText (_x >> "descriptionShort"), count _slots, count _textures, _missing, fileExists _icon];

    // A ground holder shows a vest with its config textures and without a body. It lies on its back, so stand it up.
    // Where it hangs then depends on the direction: [camera offset, holder dir and up]
    private _holder = createVehicle ["GroundWeaponHolder_Scripted", [0, 0, 0], [], 0, "CAN_COLLIDE"];
    _holder enableSimulation false;
    _holder addItemCargoGlobal [_name, 1];
    {
        _x params ["_view", "_offset", "_dirAndUp"];
        _holder setPosASL _origin;
        _holder setVectorDirAndUp _dirAndUp;
        _cam setPosASL (_origin vectorAdd _offset);
        _cam setVectorDirAndUp [[0, 1, 0], [0, 0, 1]];
        {
            _x params ["_shade", "_colour"];
            { _x setObjectTexture [0, _colour] } forEach _wall;
            uiSleep ([0.5, 2] select (_shade == "black")); // the first one also waits for the vest's textures
            screenshot format ["%1_%2_%3.png", _name, _view, _shade];
            uiSleep 0.3;
        } forEach [["black", "#(rgb,8,8,3)color(0,0,0,1)"], ["white", "#(rgb,8,8,3)color(1,1,1,1)"]];
    } forEach [
        ["front", [-0.11, -5.92, 0.78], [[0, 0, 1], [0, 1, 0]]],
        ["back", [0.07, -4.08, 0.23], [[0, 0, 1], [0, -1, 0]]]
    ];
    deleteVehicle _holder;
} forEach _vests;

diag_log text "RMB_DONE";
uiSleep 2;
endMission "END1";
