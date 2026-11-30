// ============================================================
// MSE (placeholder name) - FST hover IFV
// FST\FST_Vehicles\FST_Vehicles_Land\FST_Vehicles_Land_APC\FST_Vehicles_Land_APC_MSE\config.cpp
//
// Laid out after the FST Sabre APC. Same TankX hover drive (hidden wheels), the Sabre's engine
// sound layers and TFAR intercom, and the Sabre's shared armor status display. Model: MSE v3.
// "MSE" and every FST_*MSE* class name are placeholders until the vehicle is named.
// Horns are deliberately left off for now.
// ============================================================

// Runtime dependencies: the Sabre APC addon supplies the armor status display (RscTitles
// FST_SabreArmorStatus, fn_showVehicleArmorStatus.sqf) and the FST_VW_ weapon bases.
class CfgPatches
{
	class FST_Vehicles_Land_APC_MSE
	{
		requiredAddons[]=
		{
			"FST_Common",
			"FST_Core",
			"FST_Vehicles_Weapons",
			"FST_Vehicles_Land_SabreAPC",
			"A3_Armor_F_Gamma"
		};
		requiredVersion=0.1;
		units[]=
		{
			"FST_Vehicle_Land_MSE"
		};
		weapons[]=
		{
			"FST_VW_MSE_50mm_Cannon",
			"FST_VW_MSE_50mm_AP_Cannon",
			"FST_VW_MSE_VLS_Launcher"
		};
	};
};

// External classes, declared exactly as the Sabre APC config declares them.
class SensorTemplatePassiveRadar;
class SensorTemplateAntiRadiation;
class SensorTemplateActiveRadar;
class SensorTemplateIR;
class SensorTemplateVisual;
class SensorTemplateMan;
class SensorTemplateLaser;
class SensorTemplateNV;
class SensorTemplateDataLink;
class RscText;
class DefaultVehicleSystemsDisplayManagerLeft
{
	class components;
};
class DefaultVehicleSystemsDisplayManagerRight
{
	class components;
};
class VehicleSystemsTemplateLeftDriver: DefaultVehicleSystemsDisplayManagerLeft
{
	class components;
};
class VehicleSystemsTemplateRightDriver: DefaultVehicleSystemsDisplayManagerRight
{
	class components;
};
class VehicleSystemsTemplateLeftCommander: DefaultVehicleSystemsDisplayManagerLeft
{
	class components;
};
class VehicleSystemsTemplateRightCommander: DefaultVehicleSystemsDisplayManagerRight
{
	class components;
};
class VehicleSystemsTemplateLeftGunner: DefaultVehicleSystemsDisplayManagerLeft
{
	class components;
};
class VehicleSystemsTemplateRightGunner: DefaultVehicleSystemsDisplayManagerRight
{
	class components;
};
class DefaultEventHandlers;
class WeaponFireGun;
class WeaponCloudsGun;
class WeaponFireMGun;
class WeaponCloudsMGun;
class RCWSOptics;
class Optics_Armored;
class Optics_Commander_01: Optics_Armored
{
	class Wide;
	class Medium;
	class Narrow;
};
class Optics_Gunner_APC_01: Optics_Armored
{
	class Wide;
	class Medium;
	class Narrow;
};
class Optics_Gunner_MBT_01: Optics_Armored
{
	class Wide;
	class Medium;
	class Narrow;
};
// Persistent in-vehicle armor display; populated by fn_showSabreArmorStatus.sqf.

// ------------------------------------------------------------
// Weapons. Kept in this addon so the vehicle is self-contained; they can move into
// FST_Vehicles_Weapons later. Balance numbers are first-pass placeholders scaled from the Sabre.
// ------------------------------------------------------------
class CfgAmmo
{
	class FST_VW_Bolt_30mm_HE;
	class FST_VW_Bolt_30mm_AP;
	class FST_VW_SabreAPC_LG_Missile;

	class FST_VW_MSE_Bolt_50mm_HE: FST_VW_Bolt_30mm_HE
	{
		effectFly = "FST_VW_FX_Emissive_Bolt_40mm";
		hit = 130;
		indirectHit = 38;
		indirectHitRange = 5;
		caliber = 4.5;
		typicalSpeed = 1000;
		ACE_caliber = 50;
		ACE_bulletLength = 290;
		ACE_bulletMass = 1500;
		ACE_muzzleVelocities[] = {900, 960, 1000};
		ace_frag_metal = 420;
		ace_frag_charge = 120;
	};
	class FST_VW_MSE_Bolt_50mm_AP: FST_VW_Bolt_30mm_AP
	{
		effectFly = "FST_VW_FX_Emissive_Bolt_40mm";
		hit = 420;
		caliber = 9;
		typicalSpeed = 1100;
		ACE_caliber = 50;
		ACE_bulletLength = 290;
		ACE_bulletMass = 1700;
		ACE_muzzleVelocities[] = {980, 1050, 1100};
	};
	// Launched straight up out of the turret's VLS pod, then turns onto the locked target
	// (Titan-style top attack). Needs a lock: IR, or the commander's laser.
	class FST_VW_MSE_VLS_Missile: FST_VW_SabreAPC_LG_Missile
	{
		hit = 900;
		indirectHit = 70;
		laserLock = 1;
		irLock = 1;
		missileLockCone = 180;
		missileKeepLockedCone = 180;
		initTime = 0.15;
	};
};

class CfgMagazines
{
	class FST_VW_120Rnd_30mm_HE_Bolts;
	class FST_VW_120Rnd_30mm_AP_Bolts;
	class FST_VW_4Rnd_SabreAPC_LG_Missiles;

	class FST_VW_MSE_60Rnd_50mm_HE_Bolts: FST_VW_120Rnd_30mm_HE_Bolts
	{
		displayName = "$STR_FST_MSE_MAG_50MM_HE";
		ammo = "FST_VW_MSE_Bolt_50mm_HE";
		count = 60;
		initSpeed = 1000;
	};
	class FST_VW_MSE_40Rnd_50mm_AP_Bolts: FST_VW_120Rnd_30mm_AP_Bolts
	{
		displayName = "$STR_FST_MSE_MAG_50MM_AP";
		ammo = "FST_VW_MSE_Bolt_50mm_AP";
		count = 40;
		initSpeed = 1100;
	};
	class FST_VW_MSE_8Rnd_VLS_Missiles: FST_VW_4Rnd_SabreAPC_LG_Missiles
	{
		displayName = "$STR_FST_MSE_MAG_VLS";
		ammo = "FST_VW_MSE_VLS_Missile";
		count = 8;
	};
};

class CfgWeapons
{
	class FST_VW_Sabre_30mm_Cannon
	{
		class manual;
		class close;
		class short;
		class medium;
		class far;
	};
	class FST_VW_Sabre_LG_MissileLauncher;
	class Laserdesignator_mounted;

	// Slower, heavier than the Sabre's 30 mm.
	class FST_VW_MSE_50mm_Cannon: FST_VW_Sabre_30mm_Cannon
	{
		displayName = "$STR_FST_MSE_WPN_50MM";
		magazines[] = {"FST_VW_MSE_60Rnd_50mm_HE_Bolts"};
		discreteDistanceCameraPoint = "gunnerview";
		class manual: manual {reloadTime = 0.75;};
		class close: close {reloadTime = 0.75;};
		class short: short {reloadTime = 0.75;};
		class medium: medium {reloadTime = 0.75;};
		class far: far {reloadTime = 0.75;};
	};
	class FST_VW_MSE_50mm_AP_Cannon: FST_VW_MSE_50mm_Cannon
	{
		displayName = "$STR_FST_MSE_WPN_50MM_AP";
		magazines[] = {"FST_VW_MSE_40Rnd_50mm_AP_Bolts"};
	};
	class FST_VW_MSE_VLS_Launcher: FST_VW_Sabre_LG_MissileLauncher
	{
		displayName = "$STR_FST_MSE_WPN_VLS";
		magazines[] = {"FST_VW_MSE_8Rnd_VLS_Missiles"};
		magazineReloadTime = 30;
	};
};

class CfgVehicles
{
	class LandVehicle;
	class Tank: LandVehicle
	{
		class NewTurret;
		class Sounds;
		class HitPoints;
		class ACE_SelfActions;
	};
	class Tank_F: Tank
	{
		class Turrets
		{
			class MainTurret: NewTurret
			{
				class Turrets
				{
					class CommanderOptics;
				};
			};
		};
		class Components;
		class AnimationSources;
		class ViewPilot;
		class CargoTurret;
		class ViewOptics;
		class ViewGunner;
		class ViewCargo;
		class HeadLimits;
		class ACE_SelfActions: ACE_SelfActions{};
		class HitPoints: HitPoints
		{
			class HitHull;
			class HitEngine;
			class HitLTrack;
			class HitRTrack;
			class HitFuel;
		};
		class Sounds: Sounds
		{
			class Engine;
			class Movement;
		};
	};
	class FST_Vehicle_Land_MSE_Base: Tank_F
	{
		// Third-party airlift integration (same as the Sabre).
		tas_canBlift = 1;
		tas_liftVars = "[[[[-10, 0, -6]] ], [0], [0]]";
		author="Maldova";
		mapSize=8;
		// Hover drive: the Sabre APC's TankX tune, riding 12 hidden wheels with almost no travel.
		// It drives like the Sabre until it is retuned in game.
		simulation="tankX";
		mass=80000;
		fuelCapacity=80;
		brakeIdleSpeed=0.95;
		maxSpeed=85;
		normalSpeedForwardCoef=0.58;
		slowSpeedForwardCoef=0.24;
		engineMOI=14;
		dampingRateFullThrottle=0.35;
		dampingRateZeroThrottleClutchEngaged=1.15;
		dampingRateZeroThrottleClutchDisengaged=0.9;
		enginePower=2150;
		maxOmega=345.57501;
		minOmega=146.608;
		redRpm=7500;
		idleRpm=850;
		peakTorque=35000;
		// Engine-speed and torque samples; retain the ratio form when retuning targets.
		torqueCurve[]=
		{
			{0,0},

			{
				"(1600/2640)",
				"(2750/2850)"
			},

			{
				"(1800/2640)",
				"(2925/2850)"
			},

			{
				"(1900/2640)",
				"(3000/2850)"
			},

			{
				"(2000/2640)",
				"(2950/2850)"
			},

			{
				"(2200/2640)",
				"(2875/2850)"
			},

			{
				"(2400/2640)",
				"(2725/2850)"
			},

			{
				"(2640/2640)",
				"(2475/2850)"
			}
		};
		thrustDelay=0.7;
		clutchStrength=170;
		latency=0.45;
		switchTime=0;
		changeGearType="rpmratio";
		changeGearOmegaRatios[]={1,0.42424199,0.45454499,0.33333299,0.939394,0.42424199,0.909091,0.63636398,0.84848499,0.66666698,1,0.66666698};
		class complexGearbox
		{
			GearboxRatios[]=
			{
				"R2",
				-5.5,
				"N",
				0,
				"D1",
				4.6999998,
				"D2",
				3.5,
				"D3",
				2.5999999,
				"D4",
				2,
				"D5",
				1.5,
				"D6",
				1.125,
				"D7",
				0.85000002
			};
			TransmissionRatios[]=
			{
				"High",
				5.5
			};
			gearBoxMode="auto";
			moveOffGear=1;
			driveString="D";
			neutralString="N";
			reverseString="R";
			transmissionDelay=0.25;
		};
		antiRollbarForceCoef=24;
		antiRollbarForceLimit=70;
		antiRollbarSpeedMin=3;
		antiRollbarSpeedMax=65;
		steerAheadSimul=0.30000001;
		steerAheadPlan=0.40000001;
		turnCoef=3.9;
		tankTurnForce=480000;
		tankTurnForceAngMinSpd=0.7;
		tankTurnForceAngSpd=0.7;
		accelAidForceCoef=0.35;
		accelAidForceYOffset=0;
		accelAidForceSpd=0.9;
		// Engine sound layers: the Sabre APC's (FST_Sounds TX180), as placeholders for MSE sounds.
		class Sounds
		{
			class EngineOnExt
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineOn.ogg",2,1,600};
				frequency = "0.85 + ((rpm / 2640) factor[(0 / 2640),(850 / 2640)]) * 0.15";
				volume = "engineOn*camPos*((rpm / 2640) factor[(0 / 2640),(300 / 2640)])*((rpm / 2640) factor[(850 / 2640),(650 / 2640)])";
			};
			class EngineOnInt
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineOn.ogg",1.4,1};
				frequency = "0.78 + ((rpm / 2640) factor[(0 / 2640),(850 / 2640)]) * 0.12";
				volume = "0.7*engineOn*(1-camPos)*((rpm / 2640) factor[(0 / 2640),(300 / 2640)])*((rpm / 2640) factor[(850 / 2640),(650 / 2640)])";
			};
			class EngineOffExt
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineOff.ogg",2,1,600};
				frequency = "0.90 + ((rpm / 2640) factor[(0 / 2640),(850 / 2640)]) * 0.10";
				volume = "(1-engineOn)*camPos*((rpm / 2640) factor[(0 / 2640),(700 / 2640)])";
			};
			class EngineOffInt
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineOff.ogg",1.4,1};
				frequency = "0.80 + ((rpm / 2640) factor[(0 / 2640),(850 / 2640)]) * 0.10";
				volume = "0.7*(1-engineOn)*(1-camPos)*((rpm / 2640) factor[(0 / 2640),(700 / 2640)])";
			};
			class Idle_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",2.4,1,480};
				frequency = "0.95 + ((rpm/ 2640) factor[(400/ 2640),(900/ 2640)])*0.05";
				volume = "engineOn*camPos*(((rpm/ 2640) factor[(100/ 2640),(200/ 2640)]) * ((rpm/ 2640) factor[(900/ 2640),(700/ 2640)]))";
			};
			class Engine
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",2.2,1,550};
				frequency = "0.98 + ((rpm/ 2640) factor[(700/ 2640),(1100/ 2640)])*0.05";
				volume = "engineOn*camPos*(((rpm/ 2640) factor[(705/ 2640),(850/ 2640)]) * ((rpm/ 2640) factor[(1100 / 2640),(950/ 2640)]))";
			};
			class Engine1_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",2.8,1,550};
				frequency = "1.01 + ((rpm/ 2640) factor[(950/ 2640),(1400/ 2640)])*0.05";
				volume = "engineOn*camPos*(((rpm/ 2640) factor[(900/ 2640),(1050/ 2640)]) * ((rpm/ 2640) factor[(1400/ 2640),(1200/ 2640)]))";
			};
			class Engine2_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",3,1,550};
				frequency = "1.04 + ((rpm/ 2640) factor[(1200/ 2640),(1700/ 2640)])*0.05";
				volume = "engineOn*camPos*(((rpm/ 2640) factor[(1170/ 2640),(1380/ 2640)]) * ((rpm/ 2640) factor[(1700/ 2640),(1500/ 2640)]))";
			};
			class Engine3_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",3,1,550};
				frequency = "1.07 + ((rpm/ 2640) factor[(1500/ 2640),(2100/ 2640)])*0.05";
				volume = "engineOn*camPos*(((rpm/ 2640) factor[(1500/ 2640),(1670/ 2640)]) * ((rpm/ 2640) factor[(2100/ 2640),(1800/ 2640)]))";
			};
			class Engine4_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",3,1,550};
				frequency = "1.10 + ((rpm/ 2640) factor[(1800/ 2640),(2300/ 2640)])*0.05";
				volume = "engineOn*camPos*(((rpm/ 2640) factor[(1780/ 2640),(2060/ 2640)]) * ((rpm/ 2640) factor[(2450/ 2640),(2200/ 2640)]))";
			};
			class Engine5_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",3,1,550};
				frequency = "1.125 + ((rpm/ 2640) factor[(2100/ 2640),(2640/ 2640)])*0.05";
				volume = "engineOn*camPos*((rpm/ 2640) factor[(2150/ 2640),(2500/ 2640)])";
			};
			class IdleThrust
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",5.6,1,550};
				frequency = "0.95 + ((rpm/ 2640) factor[(400/ 2640),(900/ 2640)])*0.05";
				volume = "engineOn*camPos*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(100/ 2640),(200/ 2640)]) * ((rpm/ 2640) factor[(900/ 2640),(700/ 2640)]))";
			};
			class EngineThrust
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",3,1,550};
				frequency = "0.98 + ((rpm/ 2640) factor[(700/ 2640),(1100/ 2640)])*0.05";
				volume = "engineOn*camPos*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(705/ 2640),(850/ 2640)]) * ((rpm/ 2640) factor[(1100 / 2640),(950/ 2640)]))";
			};
			class Engine1_Thrust_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",3,1,550};
				frequency = "1.01 + ((rpm/ 2640) factor[(950/ 2640),(1400/ 2640)])*0.05";
				volume = "engineOn*camPos*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(900/ 2640),(1050/ 2640)]) * ((rpm/ 2640) factor[(1400/ 2640),(1200/ 2640)]))";
			};
			class Engine2_Thrust_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",3,1,550};
				frequency = "1.04 + ((rpm/ 2640) factor[(1200/ 2640),(1700/ 2640)])*0.05";
				volume = "engineOn*camPos*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(1170/ 2640),(1380/ 2640)]) * ((rpm/ 2640) factor[(1700/ 2640),(1500/ 2640)]))";
			};
			class Engine3_Thrust_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",3,1,550};
				frequency = "1.07 + ((rpm/ 2640) factor[(1500/ 2640),(2100/ 2640)])*0.05";
				volume = "engineOn*camPos*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(1500/ 2640),(1670/ 2640)]) * ((rpm/ 2640) factor[(2100/ 2640),(1800/ 2640)]))";
			};
			class Engine4_Thrust_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",3,1,550};
				frequency = "1.10 + ((rpm/ 2640) factor[(1800/ 2640),(2300/ 2640)])*0.05";
				volume = "engineOn*camPos*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(1780/ 2640),(2060/ 2640)]) * ((rpm/ 2640) factor[(2450/ 2640),(2200/ 2640)]))";
			};
			class Engine5_Thrust_ext
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdle.ogg",3,1,550};
				frequency = "1.125 + ((rpm/ 2640) factor[(2100/ 2640),(2640/ 2640)])*0.05";
				volume = "engineOn*camPos*(0.4+(0.6*(thrust factor[0.1,1])))*((rpm/ 2640) factor[(2150/ 2640),(2500/ 2640)])";
			};
			class Idle_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",3.3,1};
				frequency = "0.95 + ((rpm/ 2640) factor[(400/ 2640),(900/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(((rpm/ 2640) factor[(100/ 2640),(200/ 2640)]) * ((rpm/ 2640) factor[(900/ 2640),(700/ 2640)]))";
			};
			class Engine_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",2,1};
				frequency = "0.98 + ((rpm/ 2640) factor[(700/ 2640),(1100/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(((rpm/ 2640) factor[(705/ 2640),(850/ 2640)]) * ((rpm/ 2640) factor[(1100 / 2640),(950/ 2640)]))";
			};
			class Engine1_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",2,1};
				frequency = "1.01 + ((rpm/ 2640) factor[(950/ 2640),(1400/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(((rpm/ 2640) factor[(900/ 2640),(1050/ 2640)]) * ((rpm/ 2640) factor[(1400/ 2640),(1200/ 2640)]))";
			};
			class Engine2_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",2,1};
				frequency = "1.04 + ((rpm/ 2640) factor[(1200/ 2640),(1700/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(((rpm/ 2640) factor[(1170/ 2640),(1380/ 2640)]) * ((rpm/ 2640) factor[(1700/ 2640),(1500/ 2640)]))";
			};
			class Engine3_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",2,1};
				frequency = "1.07 + ((rpm/ 2640) factor[(1500/ 2640),(2100/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(((rpm/ 2640) factor[(1500/ 2640),(1670/ 2640)]) * ((rpm/ 2640) factor[(2100/ 2640),(1800/ 2640)]))";
			};
			class Engine4_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",2.2,1};
				frequency = "1.10 + ((rpm/ 2640) factor[(1800/ 2640),(2300/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(((rpm/ 2640) factor[(1780/ 2640),(2060/ 2640)]) * ((rpm/ 2640) factor[(2450/ 2640),(2200/ 2640)]))";
			};
			class Engine5_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",2.5,1};
				frequency = "1.125 + ((rpm/ 2640) factor[(2100/ 2640),(2640/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*((rpm/ 2640) factor[(2150/ 2640),(2500/ 2640)])";
			};
			class IdleThrust_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",2.5,1};
				frequency = "0.95 + ((rpm/ 2640) factor[(400/ 2640),(900/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(100/ 2640),(200/ 2640)]) * ((rpm/ 2640) factor[(900/ 2640),(700/ 2640)]))";
			};
			class EngineThrust_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",2,1};
				frequency = "0.98 + ((rpm/ 2640) factor[(700/ 2640),(1100/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(705/ 2640),(850/ 2640)]) * ((rpm/ 2640) factor[(1100 / 2640),(950/ 2640)]))";
			};
			class Engine1_Thrust_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",2,1};
				frequency = "1.01 + ((rpm/ 2640) factor[(950/ 2640),(1400/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(900/ 2640),(1050/ 2640)]) * ((rpm/ 2640) factor[(1400/ 2640),(1200/ 2640)]))";
			};
			class Engine2_Thrust_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",2,1};
				frequency = "1.04 + ((rpm/ 2640) factor[(1200/ 2640),(1700/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(1170/ 2640),(1380/ 2640)]) * ((rpm/ 2640) factor[(1700/ 2640),(1500/ 2640)]))";
			};
			class Engine3_Thrust_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",4,1};
				frequency = "1.07 + ((rpm/ 2640) factor[(1500/ 2640),(2100/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(1500/ 2640),(1670/ 2640)]) * ((rpm/ 2640) factor[(2100/ 2640),(1800/ 2640)]))";
			};
			class Engine4_Thrust_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",4.48808,1};
				frequency = "1.10 + ((rpm/ 2640) factor[(1800/ 2640),(2300/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(0.4+(0.6*(thrust factor[0.1,1])))*(((rpm/ 2640) factor[(1780/ 2640),(2060/ 2640)]) * ((rpm/ 2640) factor[(2450/ 2640),(2200/ 2640)]))";
			};
			class Engine5_Thrust_int
			{
				sound[] = {"FST\FST_Sounds\Weapons\TX180_EngineIdleInternal.ogg",5.0357,1};
				frequency = "1.125 + ((rpm/ 2640) factor[(2100/ 2640),(2640/ 2640)])*0.05";
				volume = "engineOn*(1-camPos)*(0.4+(0.6*(thrust factor[0.1,1])))*((rpm/ 2640) factor[(2150/ 2640),(2500/ 2640)])";
			};
			class NoiseInt
			{
				sound[] = {"A3\sounds_f\vehicles\armor\noises\noise_tank_int_1",0.501187,1};
				frequency = "1";
				volume = "(1-camPos)*(angVelocity max 0.04)*(speed factor[4, 15])";
			};
			class NoiseExt
			{
				sound[] = {"A3\sounds_f\vehicles\armor\noises\noise_tank_ext_1",0.891251,1,50};
				frequency = "1";
				volume = "camPos*(angVelocity max 0.04)*(speed factor[4, 15])";
			};
			class ThreadsOutH0
			{
				sound[] = {"",0.398107,1,140};
				frequency = "1";
				volume = "engineOn*camPos*(1-grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-0) max 0)/ 60),(((-5) max 5)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-15) max 15)/ 60),(((-10) max 10)/ 60)]))";
			};
			class ThreadsOutH1
			{
				sound[] = {"",0.446684,1,160};
				frequency = "1";
				volume = "engineOn*camPos*(1-grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-10) max 10)/ 60),(((-15) max 15)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-30) max 30)/ 60),(((-25) max 25)/ 60)]))";
			};
			class ThreadsOutH2
			{
				sound[] = {"",0.501187,1,180};
				frequency = "1";
				volume = "engineOn*camPos*(1-grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-25) max 25)/ 60),(((-30) max 30)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-45) max 45)/ 60),(((-40) max 40)/ 60)]))";
			};
			class ThreadsOutH3
			{
				sound[] = {"",0.562341,1,200};
				frequency = "1";
				volume = "engineOn*camPos*(1-grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-40) max 40)/ 60),(((-45) max 45)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-55) max 55)/ 60),(((-50) max 50)/ 60)]))";
			};
			class ThreadsOutH4
			{
				sound[] = {"",0.562341,1,220};
				frequency = "1";
				volume = "engineOn*camPos*(1-grass)*((((-speed*3.6) max speed*3.6)/ 60) factor[(((-49) max 49)/ 60),(((-53) max 53)/ 60)])";
			};
			class ThreadsOutS0
			{
				sound[] = {"",0.316228,1,120};
				frequency = "1";
				volume = "engineOn*(camPos)*(grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-0) max 0)/ 60),(((-5) max 5)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-15) max 15)/ 60),(((-10) max 10)/ 60)]))";
			};
			class ThreadsOutS1
			{
				sound[] = {"",0.354813,1,140};
				frequency = "1";
				volume = "engineOn*(camPos)*(grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-10) max 10)/ 60),(((-15) max 15)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-30) max 30)/ 60),(((-25) max 25)/ 60)]))";
			};
			class ThreadsOutS2
			{
				sound[] = {"",0.398107,1,160};
				frequency = "1";
				volume = "engineOn*(camPos)*(grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-25) max 25)/ 60),(((-30) max 30)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-45) max 45)/ 60),(((-40) max 40)/ 60)]))";
			};
			class ThreadsOutS3
			{
				sound[] = {"",0.446684,1,180};
				frequency = "1";
				volume = "engineOn*(camPos)*(grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-40) max 40)/ 60),(((-45) max 45)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-55) max 55)/ 60),(((-50) max 50)/ 60)]))";
			};
			class ThreadsOutS4
			{
				sound[] = {"",0.501187,1,200};
				frequency = "1";
				volume = "engineOn*(camPos)*(grass)*((((-speed*3.6) max speed*3.6)/ 60) factor[(((-49) max 49)/ 60),(((-53) max 53)/ 60)])";
			};
			class ThreadsInH0
			{
				sound[] = {"",0.251189,1};
				frequency = "1";
				volume = "engineOn*(1-camPos)*(1-grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-0) max 0)/ 60),(((-5) max 5)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-15) max 15)/ 60),(((-10) max 10)/ 60)]))";
			};
			class ThreadsInH1
			{
				sound[] = {"",0.281838,1};
				frequency = "1";
				volume = "engineOn*(1-camPos)*(1-grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-10) max 10)/ 60),(((-15) max 15)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-30) max 30)/ 60),(((-25) max 25)/ 60)]))";
			};
			class ThreadsInH2
			{
				sound[] = {"",0.316228,1};
				frequency = "1";
				volume = "engineOn*(1-camPos)*(1-grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-25) max 25)/ 60),(((-30) max 30)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-45) max 45)/ 60),(((-40) max 40)/ 60)]))";
			};
			class ThreadsInH3
			{
				sound[] = {"",0.354813,1};
				frequency = "1";
				volume = "engineOn*(1-camPos)*(1-grass)*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-40) max 40)/ 60),(((-45) max 45)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-55) max 55)/ 60),(((-50) max 50)/ 60)]))";
			};
			class ThreadsInH4
			{
				sound[] = {"",0.398107,1};
				frequency = "1";
				volume = "engineOn*(1-camPos)*(1-grass)*((((-speed*3.6) max speed*3.6)/ 60) factor[(((-49) max 49)/ 60),(((-53) max 53)/ 60)])";
			};
			class ThreadsInS0
			{
				sound[] = {"",0.316228,1};
				frequency = "1";
				volume = "engineOn*(1-camPos)*grass*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-0) max 0)/ 60),(((-5) max 5)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-15) max 15)/ 60),(((-10) max 10)/ 60)]))";
			};
			class ThreadsInS1
			{
				sound[] = {"",0.316228,1};
				frequency = "1";
				volume = "engineOn*(1-camPos)*grass*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-10) max 10)/ 60),(((-15) max 15)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-30) max 30)/ 60),(((-25) max 25)/ 60)]))";
			};
			class ThreadsInS2
			{
				sound[] = {"",0.354813,1};
				frequency = "1";
				volume = "engineOn*(1-camPos)*grass*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-25) max 25)/ 60),(((-30) max 30)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-45) max 45)/ 60),(((-40) max 40)/ 60)]))";
			};
			class ThreadsInS3
			{
				sound[] = {"",0.354813,1};
				frequency = "1";
				volume = "engineOn*(1-camPos)*grass*(((((-speed*3.6) max speed*3.6)/ 60) factor[(((-40) max 40)/ 60),(((-45) max 45)/ 60)]) * ((((-speed*3.6) max speed*3.6)/ 60) factor[(((-55) max 55)/ 60),(((-50) max 50)/ 60)]))";
			};
			class ThreadsInS4
			{
				sound[] = {"",0.398107,1};
				frequency = "1";
				volume = "engineOn*(1-camPos)*grass*((((-speed*3.6) max speed*3.6)/ 60) factor[(((-49) max 49)/ 60),(((-53) max 53)/ 60)])";
			};
		};
		class Wheels
		{
			class L2
			{
				boneName = "wheel_podkolol1";
				center = "wheel_1_2_axis";
				boundary = "wheel_1_2_bound";
				suspTravelDirection[] = {0,-1,0};
				damping = 180;
				steering = 0;
				side = "left";
				weight = 100;
				mass = 180;
				MOI = 12;
				latStiffX = 100;
				latStiffY = 1600;
				longitudinalStiffnessPerUnitGravity = 65000;
				maxBrakeTorque = 900;
				sprungMass = -1;
				springStrength = 28000;
				springDamperRate = 48000;
				dampingRate = 16;
				dampingRateInAir = 700;
				dampingRateDamaged = 8;
				dampingRateDestroyed = 400;
				maxDroop = 0.04;
				maxCompression = 0.04;
				frictionVsSlipGraph[] = {{0,2.0},{0.1,2.5},{0.8,2.05}};
			};
			class L3: L2 {boneName = "wheel_podkolol2"; center = "wheel_1_3_axis"; boundary = "wheel_1_3_bound";};
			class L4: L2 {boneName = "wheel_podkolol3"; center = "wheel_1_4_axis"; boundary = "wheel_1_4_bound"; maxBrakeTorque = 400;};
			class L5: L2 {boneName = "wheel_podkolol4"; center = "wheel_1_5_axis"; boundary = "wheel_1_5_bound"; maxBrakeTorque = 400;};
			class L6: L2 {boneName = "wheel_podkolol5"; center = "wheel_1_6_axis"; boundary = "wheel_1_6_bound"; maxBrakeTorque = 200;};
			class L7: L2 {boneName = "wheel_podkolol6"; center = "wheel_1_7_axis"; boundary = "wheel_1_7_bound"; maxBrakeTorque = 200;};
			class R2: L2 {boneName = "wheel_podkolop1"; center = "wheel_2_2_axis"; boundary = "wheel_2_2_bound"; side = "right";};
			class R3: R2 {boneName = "wheel_podkolop2"; center = "wheel_2_3_axis"; boundary = "wheel_2_3_bound";};
			class R4: R2 {boneName = "wheel_podkolop3"; center = "wheel_2_4_axis"; boundary = "wheel_2_4_bound"; maxBrakeTorque = 400;};
			class R5: R2 {boneName = "wheel_podkolop4"; center = "wheel_2_5_axis"; boundary = "wheel_2_5_bound"; maxBrakeTorque = 400;};
			class R6: R2 {boneName = "wheel_podkolop5"; center = "wheel_2_6_axis"; boundary = "wheel_2_6_bound"; maxBrakeTorque = 200;};
			class R7: R2 {boneName = "wheel_podkolop6"; center = "wheel_2_7_axis"; boundary = "wheel_2_7_bound"; maxBrakeTorque = 200;};
		};
		editorcategory="FST_Catagory_Vehicles_Land";
		editorSubcategory="FST_Catagory_Vehicles_Land_APC";
		scope=0;
		displayName="$STR_FST_MSE_NAME";

		// ---- crew: driver, gunner, commander (turret), 13 passengers inside (no firing seats)
		hasCommander=1;
		commanderCanSee=31;
		commanderForceOptics=0;
		memoryPointDriverOptics[]={"driverview"};
		driverOpticsModel="\A3\weapons_f\reticle\optics_empty";
		driverForceOptics=0;
		driverInfoPanelCameraPos="driverview";
		driverLeftHandAnimName="drivewheel";
		driverRightHandAnimName="drivewheel";
		driverLeftLegAnimName="pedal_brake";
		driverRightLegAnimName="pedal_thrust";
		viewDriverShadowAmb=0.5;
		viewDriverShadowDiff=0.050000001;
		transportSoldier=13;
		cargoProxyIndexes[]={1,2,3,4,5,6,7,8,9,10,11,12,13};
		memoryPointsGetInDriver="pos driver";
		memoryPointsGetInDriverDir="pos driver dir";
		memoryPointsGetInCargo="pos cargo";
		memoryPointsGetInCargoDir="pos cargo dir";
		getInAction="GetInLow";
		getOutAction="GetOutLow";
		cargoGetInAction[]={"GetInLow"};
		cargoGetOutAction[]={"GetOutLow"};
		cargoAction[]=
		{
			"passenger_apc_narrow_generic01",
			"passenger_apc_narrow_generic02",
			"passenger_apc_narrow_generic03"
		};
		ejectDeadCargo=1;
		ejectDeadDriver=1;
		maxFordingDepth=8;
		waterResistance=9.9999997e-005;
		waterDamageEngine=0;
		LODDriverTurnedin=1100;
		LODDriverTurnedOut=0;
		LODDriverOpticsIn=1202;
		driverAction="Driver_MBT_03_cannon_F_out";
		driverInAction="Driver_MBT_03_cannon_F_in";
		extCameraPosition[]={0,3,-11};
		forceHideDriver=1;
		forceHideCargo=0;
		viewDriverInExternal=1;
		class ViewOptics: ViewOptics
		{
			visionMode[]={"Normal","NVG"};
			initFov=0.25;
			minFov=0.15000001;
			maxFov=0.25;
		};
		class ViewPilot: ViewPilot
		{
			initAngleX=-3;
			initAngleY=0;
			initFov=0.89999998;
			minFov=0.25;
			maxFov=1.25;
			minAngleX=-75;
			maxAngleX=75;
			minAngleY=-150;
			maxAngleY=150;
			minMoveX=0;
			maxMoveX=0;
			minMoveY=-0.075000003;
			maxMoveY=0.075000003;
			minMoveZ=-0.075000003;
			maxMoveZ=0.1;
		};

		// ---- armor (Sabre values; tune in game)
		armor=600;
		armorLights=1.2;
		armorStructural=4;
		crewExplosionProtection=0.99989998;
		damageResistance=0.0054700002;
		cost=2500000;
		crewVulnerable=0;
		epeImpulseDamageCoef=5;
		waterPPInVehicle=0;
		canFloat=1;
		waterResistanceCoef=0.00025;
		waterLeakiness=0;
		waterSpeedFactor=1.25;
		waterAngularDampingCoef=0.35;
		waterLinearDampingCoefX=0.08;
		waterLinearDampingCoefY=0.12;
		engineShiftY=0.8;
		wheelCircumference=1.8849556;	// 2 * pi * 0.30 m hidden wheel radius
		tracksSpeed=1.4;
		model="FST\FST_Vehicles\FST_Vehicles_Land\FST_Vehicles_Land_APC\FST_Vehicles_Land_APC_MSE\FST_Vehicles_Land_APC_MSE_Model.p3d";
		picture="\A3\armor_f_gamma\MBT_01\Data\UI\Slammer_M2A1_Base_ca.paa";	// placeholder until MSE has its own
		Icon="iconTank";	// placeholder
		hideWeaponsDriver=1;
		hideWeaponsCargo=1;
		weapons[]={};
		magazines[]={};

		// Hull hit points. armorComponent = Fire Geometry component, name = HitPoints LOD selection;
		// both exist in the MSE v3 model. Visual damage swaps the hull/turret/gun texture sections.
		class HitPoints: HitPoints
		{
			class HitHull: HitHull
			{
				armor=1;
				material=-1;
				armorComponent="hit_hull";
				name="hit_hull_point";
				visual="camo1";
				passThrough=1;
				minimalHit=0.14;
				explosionShielding=0.2;
				radius=0.4;
			};
			class HitFrontArmor: HitHull
			{
				armor=2.5;
				armorComponent="FrontArmor";
				name="hit_front_armor";
				displayName="$STR_FST_MSE_HIT_FRONT_ARMOR";
				visual="-";
				passThrough=0.2;
				minimalHit=0.08;
				explosionShielding=0.8;
				radius=0.35;
			};
			class HitLSideArmor: HitHull
			{
				armor=2;
				armorComponent="LSideArmor";
				name="hit_lside_armor";
				displayName="$STR_FST_MSE_HIT_LEFT_ARMOR";
				visual="-";
				passThrough=0.35;
				minimalHit=0.08;
				explosionShielding=0.7;
				radius=0.4;
			};
			class HitRSideArmor: HitLSideArmor
			{
				armorComponent="RSideArmor";
				name="hit_rside_armor";
				displayName="$STR_FST_MSE_HIT_RIGHT_ARMOR";
			};
			class HitRearArmor: HitHull
			{
				armor=1.25;
				armorComponent="RearArmor";
				name="hit_rear_armor";
				displayName="$STR_FST_MSE_HIT_REAR_ARMOR";
				visual="-";
				passThrough=0.55;
				minimalHit=0.08;
				explosionShielding=0.55;
				radius=0.35;
			};
			class HitBottomArmor: HitHull
			{
				armor=1.125;
				armorComponent="BottomArmor";
				name="hit_bottom_armor";
				displayName="$STR_FST_MSE_HIT_BOTTOM_ARMOR";
				visual="-";
				passThrough=0.8;
				minimalHit=0.08;
				explosionShielding=0.19;
				radius=0.4;
			};
			class HitEngine: HitEngine
			{
				armor=1.25;
				material=-1;
				armorComponent="hit_engine";
				name="hit_engine_point";
				displayName="$STR_FST_MSE_HIT_ENGINE";
				visual="-";
				passThrough=0.2;
				minimalHit=0.2;
				explosionShielding=0.3;
				radius=0.35;
			};
			class HitFuel: HitFuel
			{
				armor=1.1;
				material=-1;
				armorComponent="hit_fuel";
				name="hit_fuel_point";
				displayName="$STR_FST_MSE_HIT_FUEL";
				visual="-";
				passThrough=0.1;
				minimalHit=0.1;
				explosionShielding=0.4;
				radius=0.3;
			};
			class HitRearDoor: HitHull
			{
				armor=1.2;
				armorComponent="RearDoorArmor";
				name="hit_rear_door";
				displayName="$STR_FST_MSE_HIT_REAR_DOOR";
				visual="-";
				passThrough=0.4;
				minimalHit=0.08;
				explosionShielding=0.4;
				radius=0.35;
			};
			// The "tracks" are the left and right repulsor strips (TankX still calls them tracks).
			class HitLTrack: HitLTrack
			{
				armor=1.25;
				material=-1;
				armorComponent="LeftTrackArmor";
				name="hit_trackl_point";
				displayName="$STR_FST_MSE_HIT_LEFT_REPULSOR";
				visual="-";
				passThrough=0.2;
				minimalHit=0.08;
				explosionShielding=0.8;
				radius=0.5;
			};
			class HitRTrack: HitRTrack
			{
				armor=1.25;
				material=-1;
				armorComponent="RightTrackArmor";
				name="hit_trackr_point";
				displayName="$STR_FST_MSE_HIT_RIGHT_REPULSOR";
				visual="-";
				passThrough=0.2;
				minimalHit=0.08;
				explosionShielding=0.8;
				radius=0.5;
			};
		};
		class Exhausts
		{
			class Exhaust1
			{
				position="exhaust_l";
				direction="exhaust_l_dir";
				effect="ExhaustsEffectAMV";
			};
			class Exhaust2
			{
				position="exhaust_r";
				direction="exhaust_r_dir";
				effect="ExhaustsEffectAMV";
			};
		};
		// Headlights in the arm-end lens clusters.
		class Reflectors
		{
			class Left
			{
				color[]={1900,1300,950};
				ambient[]={5,5,5};
				position="light_l";
				direction="light_l_end";
				hitpoint="light_l";
				selection="light_l";
				size=1;
				innerAngle=12;
				outerAngle=60;
				coneFadeCoef=10;
				intensity=6;
				useFlare=1;
				dayLight=0;
				flareSize=1;
				class Attenuation
				{
					start=1;
					constant=0;
					linear=0;
					quadratic=0.1;
					hardLimitStart=75;
					hardLimitEnd=180;
				};
			};
			class Right: Left
			{
				position="light_r";
				direction="light_r_end";
				hitpoint="light_r";
				selection="light_r";
			};
		};
		aggregateReflectors[]={{"Left","Right"}};
		insideSoundCoef=0.89999998;
		threat[]={0.80000001,1,0.30000001};
		TFAR_hasIntercom=1;
		TFAR_defaultIntercomSlot=2;
		class ACE_SelfActions: ACE_SelfActions
		{
			class TFAR_IntercomChannel
			{
				displayName="$STR_tfar_core_Intercom_ACESelfAction_Name";
				condition="true";
				statement="";
				icon="";
				class TFAR_IntercomChannel_disabled
				{
					displayName="Disabled";
					condition="_vehicle = vehicle ACE_Player; _intercom = _vehicle getVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],-2]; if (_intercom == -2) then {_intercom = _vehicle getVariable ['TFAR_defaultIntercomSlot',TFAR_defaultIntercomSlot]}; _intercom != 0";
					statement="(vehicle ACE_Player) setVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],0,true];";
				};
				class TFAR_IntercomChannel_Crew
				{
					displayName="Crew";
					condition="_vehicle = vehicle ACE_Player; _intercom = _vehicle getVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],-2]; if (_intercom == -2) then {_intercom = _vehicle getVariable ['TFAR_defaultIntercomSlot',TFAR_defaultIntercomSlot]}; _intercom != -1";
					statement="(vehicle ACE_Player) setVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],-1,true];";
				};
				class TFAR_IntercomChannel_Command
				{
					displayName="Command";
					condition="_vehicle = vehicle ACE_Player; _intercom = _vehicle getVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],-2]; if (_intercom == -2) then {_intercom = _vehicle getVariable ['TFAR_defaultIntercomSlot',TFAR_defaultIntercomSlot]}; _intercom != 1";
					statement="(vehicle ACE_Player) setVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],1,true];";
				};
				class TFAR_IntercomChannel_Passengers
				{
					displayName="Passengers";
					condition="_vehicle = vehicle ACE_Player; _intercom = _vehicle getVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],-2]; if (_intercom == -2) then {_intercom = _vehicle getVariable ['TFAR_defaultIntercomSlot',TFAR_defaultIntercomSlot]}; _intercom != 2";
					statement="(vehicle ACE_Player) setVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],2,true];";
				};
				class TFAR_IntercomChannel_Misc
				{
					displayName="Misc";
					condition="_vehicle = vehicle ACE_Player; _intercom = _vehicle getVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],-2]; if (_intercom == -2) then {_intercom = _vehicle getVariable ['TFAR_defaultIntercomSlot',TFAR_defaultIntercomSlot]}; _intercom != 3";
					statement="(vehicle ACE_Player) setVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],3,true];";
				};
				class TFAR_IntercomChannel_SeraphsSearchHistory
				{
					displayName="Seraph's Search History";
					condition="_vehicle = vehicle ACE_Player; _intercom = _vehicle getVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],-2]; if (_intercom == -2) then {_intercom = _vehicle getVariable ['TFAR_defaultIntercomSlot',TFAR_defaultIntercomSlot]}; _intercom != 4";
					statement="(vehicle ACE_Player) setVariable [format ['TFAR_IntercomSlot_%1',(netID ACE_Player)],4,true];";
				};
			};
		};
		soundLocked[]={"\A3\Sounds_F\weapons\Rockets\opfor_lock_1",1,1};
		soundIncommingMissile[]={"\A3\Sounds_F\vehicles\air\noises\alarm_locked_by_missile_1",0.31622776,1};

		class Turrets: Turrets
		{
			// Gunner: 50 mm cannon (HE and AP) and the 8-cell VLS in the turret's left pod.
			class MainTurret: MainTurret
			{
				gunnerName="$STR_FST_MSE_GUNNER";
				proxyType="CPGunner";
				proxyIndex=1;
				startEngine=0;
				hideWeaponsGunner=1;
				showCrewAim=2;
				stabilizedInAxes=3;
				body="mainTurret";
				gun="mainGun";
				animationSourceBody="mainTurret";
				animationSourceGun="mainGun";
				gunBeg="usti hlavne";
				gunEnd="konec hlavne";
				memoryPointGun="usti hlavne";
				// The VLS launches straight up from the pod's centre: missileEnd -> missileBeg points up.
				missileBeg="vls_launch_dir";
				missileEnd="vls_launch";
				weapons[]={"FST_VW_MSE_50mm_Cannon","FST_VW_MSE_50mm_AP_Cannon","FST_VW_MSE_VLS_Launcher"};
				magazines[]=
				{
					"FST_VW_MSE_60Rnd_50mm_HE_Bolts","FST_VW_MSE_60Rnd_50mm_HE_Bolts","FST_VW_MSE_60Rnd_50mm_HE_Bolts",
					"FST_VW_MSE_60Rnd_50mm_HE_Bolts","FST_VW_MSE_60Rnd_50mm_HE_Bolts",
					"FST_VW_MSE_40Rnd_50mm_AP_Bolts","FST_VW_MSE_40Rnd_50mm_AP_Bolts","FST_VW_MSE_40Rnd_50mm_AP_Bolts",
					"FST_VW_MSE_8Rnd_VLS_Missiles"
				};
				turretInfoType="RscWeaponRangeZeroing";
				discreteDistance[]={100,200,300,400,500,600,700,800,900,1000,1100,1200,1300,1400,1500,1600,1700,1800,1900,2000};
				discreteDistanceInitIndex=2;
				soundServo[]={"A3\Sounds_F\vehicles\armor\noises\servo_best",0.01,1,50};
				memoryPointGunnerOptics="gunnerview";
				gunnerOpticsEffect[]={};
				gunnerForceOptics=1;
				visionMode[]={"Normal","NVG","TI"};
				thermalMode[]={};
				gunnerOpticsShowCursor=1;
				gunnerInOpticsShowCursor=1;
				usepip=2;
				gunnerOpticsModel="\A3\weapons_f\reticle\Optics_Commander_02_F";
				gunnerOutOpticsModel="\A3\weapons_f\reticle\Optics_Commander_02_F";
				class OpticsIn: Optics_Gunner_APC_01
				{
					class Wide: Wide{};
					class Medium: Medium{};
					class Narrow: Narrow{};
				};
				gunnerAction="Saber_Driver";
				gunnerInAction="Saber_Driver";
				forceHideGunner=1;
				outGunnerMayFire=0;
				inGunnerMayFire=1;
				gunnerRightHandAnimName="";
				gunnerLeftHandAnimName="";
				gunnerFireAlsoInInternalCamera=1;
				viewGunnerInExternal=1;
				commanding=1;
				// Full 360 traverse. Level, the barrel clips through the engine drum within ~46 deg of
				// straight aft (visual only; the muzzle clears it). To forbid that arc instead, use
				// minTurn=-134; maxTurn=134;
				minTurn=-360;
				maxTurn=360;
				initTurn=0;
				minElev=-6;		// the brow limits depression over the front arc
				maxElev=45;
				initElev=0;
				maxHorizontalRotSpeed=0.72;
				LODTurnedOut=1000;
				LODTurnedIn=1000;
				memoryPointsGetInGunner="pos gunner";
				memoryPointsGetInGunnerDir="pos gunner dir";
				gunnerGetInAction="GetInLow";
				gunnerGetOutAction="GetOutLow";
				class HitPoints
				{
					class HitTurret
					{
						armor=1.2;
						material=-1;
						name="vez";
						visual="camo2";
						passThrough=0;
						minimalHit=0.02;
						explosionShielding=0.3;
						radius=0.25;
						isTurret=1;
					};
					class HitGun
					{
						armor=1.2;
						material=-1;
						name="zbran";
						visual="camo3";
						passThrough=0;
						minimalHit=0;
						explosionShielding=1;
						radius=0.25;
						isGun=1;
					};
				};
				class ViewOptics: RCWSOptics
				{
					visionMode[]={"Normal","TI"};
				};
				class Components: Components
				{
					class VehicleSystemsDisplayManagerComponentLeft: VehicleSystemsTemplateLeftGunner
					{
						class Components: components
						{
							class SensorDisplay
							{
								componentType="SensorsDisplayComponent";
								range[]={800,400,200,1600};
								resource="RscCustomInfoSensors";
							};
						};
					};
					class VehicleSystemsDisplayManagerComponentRight: VehicleSystemsTemplateRightGunner
					{
						defaultDisplay="SensorDisplay";
						class Components: components
						{
							class SensorDisplay
							{
								componentType="SensorsDisplayComponent";
								range[]={800,400,200,1600};
								resource="RscCustomInfoSensors";
							};
						};
					};
				};
				class Turrets: Turrets
				{
					// Commander: independent sight on the turret roof with a laser designator, so the
					// commander can lase targets for the VLS. Turns out through the roof hatch.
					class CommanderOptics: CommanderOptics
					{
						gunnerName="$STR_FST_MSE_COMMANDER";
						proxyType="CPCommander";
						proxyIndex=1;
						primaryObserver=1;
						commanding=2;
						startEngine=0;
						body="comTurret";
						gun="comGun";
						animationSourceBody="comTurret";
						animationSourceGun="comGun";
						animationSourceHatch="hatch_commander_rotate";
						memoryPointGunnerOptics="commanderview";
						memoryPointGunnerOutOptics="commanderview";
						gunBeg="commanderview_dir";
						gunEnd="commanderview";
						memoryPointGun="commanderview_dir";
						weapons[]={"Laserdesignator_mounted"};
						magazines[]={"Laserbatteries"};
						turretInfoType="RscOptics_crows";
						stabilizedInAxes=3;
						showCrewAim=2;
						soundServo[]={"A3\Sounds_F\vehicles\armor\noises\servo_best",0.01,1,50};
						gunnerOpticsModel="\A3\weapons_f\reticle\Optics_Commander_02_F";
						gunnerOutOpticsModel="";
						gunnerForceOptics=0;
						gunnerOutForceOptics=0;
						gunnerOpticsShowCursor=1;
						gunnerInOpticsShowCursor=1;
						gunnerOutOpticsShowCursor=1;
						usepip=2;
						visionMode[]={"Normal","NVG","TI"};
						thermalMode[]={};
						class OpticsIn: Optics_Commander_01
						{
							class Wide: Wide{};
							class Medium: Medium{};
							class Narrow: Narrow{};
						};
						gunnerAction="Commander_MBT_01_cannon_F_out";
						gunnerInAction="Saber_Commander_In";
						gunnerOutAction="Commander_MBT_01_cannon_F_out";
						forceHideGunner=0;
						canHideGunner=1;
						inGunnerMayFire=1;
						outGunnerMayFire=1;
						viewGunnerInExternal=1;
						personTurretAction="vehicle_turnout_1";
						minTurn=-360;
						maxTurn=360;
						initTurn=0;
						minElev=-15;
						maxElev=40;
						initElev=0;
						minOutTurn=-135;
						maxOutTurn=135;
						initOutTurn=0;
						minOutElev=-10;
						maxOutElev=25;
						initOutElev=0;
						LODTurnedOut=1000;
						LODTurnedIn=1000;
						memoryPointsGetInGunner="pos commander";
						memoryPointsGetInGunnerDir="pos commander dir";
						gunnerGetInAction="GetInLow";
						gunnerGetOutAction="GetOutLow";
						class HitPoints {};
						class ViewOptics: RCWSOptics
						{
							visionMode[]={"Normal","TI"};
						};
					};
				};
			};
		};

		// No damage materials yet: the MSE textures and .rvmat files do not exist. When they do,
		// list them here in Sabre style (normal, damaged, destroyed per material).
		class Damage
		{
			tex[]={};
			mat[]={};
		};
		class AnimationSources: AnimationSources
		{
			class HitHull_src {source="Hit"; hitpoint="HitHull"; raw=1;};
			class HitEngine_src {source="Hit"; hitpoint="HitEngine"; raw=1;};
			class HitFrontArmor_src {source="Hit"; hitpoint="HitFrontArmor"; raw=1;};
			class HitLSideArmor_src {source="Hit"; hitpoint="HitLSideArmor"; raw=1;};
			class HitRSideArmor_src {source="Hit"; hitpoint="HitRSideArmor"; raw=1;};
			class HitRearDoor_src {source="Hit"; hitpoint="HitRearDoor"; raw=1;};
		};
		class Library
		{
			libTextDesc="$STR_FST_MSE_LIBRARY";
		};
		class TransportMagazines {};
		class TransportWeapons {};
		class TransportItems {};
	};
	class FST_Vehicle_Land_MSE_base_F: FST_Vehicle_Land_MSE_Base
	{
		crew="B_crew_F";
		typicalCargo[]={"B_Soldier_F"};
		side=1;
		faction="BLU_F";
	};
	class FST_Vehicle_Land_MSE: FST_Vehicle_Land_MSE_base_F
	{
		scope=2;
		scopeCurator=2;
		displayName="$STR_FST_MSE_NAME";
		crewExplosionProtection=1;
		LockDetectionSystem="1 + 2 + 4 + 8";
		incomingMissileDetectionSystem=16;
		ace_cargo_space=90;
		ace_cargo_hasCargo=1;
		differentialType="all_limited";
		frontRearSplit=0.5;
		frontBias=1.35;
		rearBias=1.35;
		centreBias=1.4;
		// Placeholder paint until the MSE texture set exists: plain procedural colours per section.
		hiddenSelections[]={"camo1","camo2","camo3"};
		hiddenSelectionsTextures[]=
		{
			"#(argb,8,8,3)color(0.62,0.63,0.64,1.0,co)",
			"#(argb,8,8,3)color(0.62,0.63,0.64,1.0,co)",
			"#(argb,8,8,3)color(0.26,0.27,0.28,1.0,co)"
		};
		class EventHandlers: DefaultEventHandlers
		{
			fired="_this call (uiNamespace getVariable 'BIS_fnc_effectFired');";
			init="_this call FST_MSE_fnc_initMSE;";
		};
		class UserActions
		{
			class OpenRamp
			{
				displayName="$STR_FST_MSE_ACTION_OPEN_RAMP";
				position="pos cargo";
				radius=5;
				priority=10;
				onlyForPlayer=0;
				condition="(alive this) && (this animationSourcePhase 'ramp_rotate' < 0.5)";
				statement="this animateSource ['ramp_rotate',1,false]";
			};
			class CloseRamp: OpenRamp
			{
				displayName="$STR_FST_MSE_ACTION_CLOSE_RAMP";
				condition="(alive this) && (this animationSourcePhase 'ramp_rotate' >= 0.5)";
				statement="this animateSource ['ramp_rotate',0,false]";
			};
			class OpenDriverHatch: OpenRamp
			{
				displayName="$STR_FST_MSE_ACTION_OPEN_DRIVER_HATCH";
				position="driverview";
				radius=3;
				condition="(alive this) && (player == driver this) && (this animationSourcePhase 'hatch_driver_rotate' < 0.5)";
				statement="this animateSource ['hatch_driver_rotate',1,false]";
			};
			class CloseDriverHatch: OpenDriverHatch
			{
				displayName="$STR_FST_MSE_ACTION_CLOSE_DRIVER_HATCH";
				condition="(alive this) && (player == driver this) && (this animationSourcePhase 'hatch_driver_rotate' >= 0.5)";
				statement="this animateSource ['hatch_driver_rotate',0,false]";
			};
		};
		class AnimationSources: AnimationSources
		{
			class ramp_rotate {source="user"; animPeriod=3; initPhase=0;};
			class hatch_driver_rotate {source="user"; animPeriod=1.5; initPhase=0;};
			class hatch_commander_rotate {source="user"; animPeriod=1.5; initPhase=0;};
			// Driven by fn_updateMSEOwner: lids open while the VLS is selected; rockets hide as fired.
			class vls_hatches {source="user"; animPeriod=0.6; initPhase=0;};
			class vls_rocket_1 {source="user"; animPeriod=0.01; initPhase=0;};
			class vls_rocket_2: vls_rocket_1 {};
			class vls_rocket_3: vls_rocket_1 {};
			class vls_rocket_4: vls_rocket_1 {};
			class vls_rocket_5: vls_rocket_1 {};
			class vls_rocket_6: vls_rocket_1 {};
			class vls_rocket_7: vls_rocket_1 {};
			class vls_rocket_8: vls_rocket_1 {};
		};
	};
};

class CfgFunctions
{
	class FST_MSE
	{
		tag="FST_MSE";
		class Runtime
		{
			file="FST\FST_Vehicles\FST_Vehicles_Land\FST_Vehicles_Land_APC\FST_Vehicles_Land_APC_MSE\Functions";
			class initMSE {};
			class startMSEOwner {};
			class updateMSEOwner {};
			class waterHover {};
		};
	};
};
