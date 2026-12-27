"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramError import *
from classes.systems.systemComponents.systemStockages.mainRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamError

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                main version of the class
    """

    eventClass = RamError
    target = RamTarget()

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainRam(id=70)
        instance = RamError(readOnly=False)
        assert instance.set_target_from_instance(mainInstance) == True
        assert instance.targetId == 70
        assert instance.targetClassName == "MainRam"
        assert instance.isConform == True
