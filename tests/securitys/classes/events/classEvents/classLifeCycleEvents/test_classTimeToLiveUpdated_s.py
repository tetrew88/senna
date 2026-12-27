"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_classTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassTimeToLiveUpdated
    target = MainClassTarget()
