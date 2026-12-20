// Debug console (in preview, local exec): every vest of one carrier and camouflage on a soldier, near row facing you, far row facing away.
// Set the carrier ("mbav") and camouflage ("Fleck", "Tropen", "Multi") here. Run again to reset.
// Wears BWMod's matching uniform if BWMod is loaded.
private _carrier = "mbav";
private _camo = "Fleck";

{ deleteVehicle _x } forEach (missionNamespace getVariable ["rmb_units", []]);
rmb_units = [];
private _prefix = format ["rmb_%1_", _carrier];
private _vests = "getNumber (_x >> 'scope') == 2" configClasses (configFile >> "CfgWeapons") apply { configName _x } select {
    _x find _prefix == 0 && { ("_tropentarn" in _x) == (_camo == "Tropen") } && { ("_multitarn" in _x) == (_camo == "Multi") }
};
private _uniform = "BWA3_Uniform_" + _camo;
private _dir = getDir player;
{
    private _vest = _x;
    private _side = (_forEachIndex - (count _vests - 1) / 2) * 1.5;
    {
        _x params ["_dist", "_turn"];
        private _unit = createAgent ["C_man_1", player getPos [1, _dir], [], 0, "CAN_COLLIDE"];
        _unit disableAI "ALL";
        _unit setPosATL (player modelToWorld [_side, _dist, 0]);
        _unit setDir (_dir + _turn);
        if (isClass (configFile >> "CfgWeapons" >> _uniform)) then { _unit forceAddUniform _uniform };
        _unit addVest _vest;
        rmb_units pushBack _unit;
    } forEach [[6, 180], [9, 0]];
} forEach _vests;
hint format ["%1: %2 of %3 vests applied", _carrier, { vest _x != "" } count rmb_units, count rmb_units];
