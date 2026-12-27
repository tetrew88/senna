"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemEvent import *
from classes.systems.systemComponents.operatingSystems.mainOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemEvent

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                main version of the class
    """

    eventClass = OperatingSystemEvent
    target = OperatingSystemTarget()

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainOperatingSystem(id=70)
        instance = OperatingSystemEvent(readOnly=False)
        assert instance.set_target_from_instance(mainInstance) == True
        assert instance.targetId == 70
        assert instance.targetClassName == "MainOperatingSystem"
        assert instance.isConform == True
