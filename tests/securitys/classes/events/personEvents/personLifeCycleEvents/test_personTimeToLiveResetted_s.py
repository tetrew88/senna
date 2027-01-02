"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_personTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonTimeToLiveResetted
    target = PersonTarget()
