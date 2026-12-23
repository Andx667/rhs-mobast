// Pictures for the README and the Workshop page: soldiers in BWMod's uniforms wearing the vests.
// Run with: python tools/capture/capture.py OUT_DIR tools/capture/rmb_gallery.Stratis
waitUntil { time > 1 && !isNull findDisplay 46 };
enableEnvironment false;
showHUD false;
showCinemaBorder false;
player allowDamage false;
player enableSimulation false;
hideObject player;
0 setFog 0;

// The sun behind the camera, no plants within 10 m, level ground, and the spot with the most trees in the background
(getLighting select 2) params ["_sunX", "_sunY"];
private _dir = _sunX atan2 _sunY; // the way the light travels, so also the way the camera looks
private _spot = [3000, 3000, 0];
private _best = -1;
for "_i" from 0 to 4000 do {
    private _pos = [1500 + (_i random 4500), 1500 + ((_i + 5000) random 5000), 0];
    if (!surfaceIsWater _pos && { (surfaceNormal _pos) select 2 > 0.995 }
        && { nearestTerrainObjects [_pos, [], 10, false] isEqualTo [] } && { !isOnRoad _pos }) then {
        private _behind = _pos getPos [38, _dir];
        private _trees = count nearestTerrainObjects [_behind, ["TREE", "SMALL TREE"], 24, false] - abs (getTerrainHeightASL _behind - getTerrainHeightASL _pos);
        private _heights = [-2, 0, 2] apply { getTerrainHeightASL (_pos getPos [_x, _dir + 90]) };
        _trees = _trees - 40 * (selectMax _heights - selectMin _heights); // the row of soldiers should stand level
        if (_trees > _best) then { _best = _trees; _spot = _pos };
    };
};
diag_log text format ["RMB_SPOT %1 dir %2 trees %3", _spot, _dir, _best];

private _cam = "camera" camCreate _spot;
_cam cameraEffect ["internal", "back"];
_cam camSetFov 0.3;
_cam camCommit 0;
setApertureNew [138, 138, 138, 1];

{
    _x params ["_name", "_vests"];
    private _units = [];
    {
        private _side = (_forEachIndex - (count _vests - 1) / 2) * 0.95;
        private _depth = [0, 0.5] select (_forEachIndex % 2);
        private _pos = _spot getPos [_side, _dir + 90] getPos [_depth, _dir];
        private _unit = createAgent ["B_Soldier_F", _pos, [], 0, "CAN_COLLIDE"];
        _unit disableAI "ALL";
        removeAllWeapons _unit;
        removeGoggles _unit;
        removeBackpack _unit;
        _unit unlinkItem "NVGoggles";
        private _camo = switch (true) do {
            case ("_tropentarn" in _x): { "Tropen" };
            case ("_multitarn" in _x): { "Multi" };
            default { "Fleck" };
        };
        _unit forceAddUniform ("BWA3_Uniform_" + _camo);
        _unit addHeadgear format ["rmb_ach_%1_%2tarn", ["plain", "headset"] select (_forEachIndex % 2), ["fleck", "tropen", "multi"] select (["Fleck", "Tropen", "Multi"] find _camo)]; // both versions in turn
        _unit addVest _x;
        _unit setPosATL [_pos select 0, _pos select 1, 0];
        _unit setDir (_dir + 180 - _side * 8);
        _unit switchMove "AmovPercMstpSnonWnonDnon";
        _unit spawn { uiSleep 0.5; _this enableSimulation false }; // keeps them from looking around
        _units pushBack _unit;
    } forEach _vests;
    {
        _x params ["_suffix", "_distance", "_height"];
        private _camPos = _spot getPos [_distance, _dir + 180];
        _cam setPosATL [_camPos select 0, _camPos select 1, _height];
        _cam setDir _dir;
        _cam camSetFocus [-1, -1];
        _cam camSetTarget (ATLToASL (_spot vectorAdd [0, 0, 1.2]) call { ASLToAGL _this });
        _cam camCommit 0;
        uiSleep 4;
        screenshot format ["gallery_%1%2.png", _name, _suffix];
        uiSleep 0.5;
    } forEach [["", 5.4 max (1.3 * count _vests), 1.45]]; // further away for larger groups
    { deleteVehicle _x } forEach _units;
} forEach [
    ["overview", ["rmb_mbav_grenadier_flecktarn", "rmb_mbav_rifleman_flecktarn", "rmb_mbav_machinegunner_flecktarn"]],
    ["mbav", ["rmb_mbav_carrier_flecktarn", "rmb_mbav_light_flecktarn", "rmb_mbav_rifleman_flecktarn", "rmb_mbav_machinegunner_flecktarn", "rmb_mbav_grenadier_flecktarn", "rmb_mbav_medic_flecktarn"]],
    ["tropentarn", ["rmb_mbav_grenadier_tropentarn", "rmb_mbav_rifleman_tropentarn", "rmb_mbav_machinegunner_tropentarn", "rmb_mbav_medic_tropentarn"]],
    ["multitarn", ["rmb_mbav_grenadier_multitarn", "rmb_mbav_rifleman_multitarn", "rmb_mbav_machinegunner_multitarn", "rmb_mbav_medic_multitarn"]]
];

diag_log text "RMB_DONE";
uiSleep 1;
endMission "END1";
