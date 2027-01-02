"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessTimeToLiveResetted
    target = PersonAccessTarget()
