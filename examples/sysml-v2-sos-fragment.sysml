// Фрагмент SysML v2 для верхнего уровня SoS (обобщённый пример)
package MetaProject_SoS {
    private import ScalarValues::*;

    part def RegionSoS {
        attribute name : String = "Demo Region";
        part waterSystem : WaterSystem;
        part energySystem : EnergySystem;
        part transportSystem : TransportSystem;
        part digitalPlatform : DigitalPlatform;
    }

    part def WaterSystem {
        attribute capacity : Real; // единицы и provenance задаются в LinkML/StrictDoc
    }
    part def EnergySystem;
    part def TransportSystem;
    part def DigitalPlatform;

    requirement def CapacityRequirement {
        subject r : RegionSoS;
        doc /* UID REQ-DEMO-001; формулировка и статус хранятся в StrictDoc. */
        require constraint { r.waterSystem.capacity >= 0.0 }
    }
}
