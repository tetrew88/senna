"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessTimeToLiveUpdated
    target = PersonAccessTarget()
