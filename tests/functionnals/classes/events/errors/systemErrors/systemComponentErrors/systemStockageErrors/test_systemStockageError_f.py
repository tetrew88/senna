"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageError import *
from classes.systems.systemComponents.systemStockages.mainSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageError

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                main version of the class
    """

    eventClass = SystemStockageError
    target = SystemStockageTarget()

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainSystemStockage(id=70)
        instance = SystemStockageError(readOnly=False)
        assert instance.set_target_from_instance(mainInstance) == True
        assert instance.targetId == 70
        assert instance.targetClassName == "MainSystemStockage"
        assert instance.isConform == True
