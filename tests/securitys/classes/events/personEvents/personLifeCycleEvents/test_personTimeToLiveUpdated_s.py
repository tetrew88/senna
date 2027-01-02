"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonTimeToLiveUpdated
    target = PersonTarget()
