"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessTimeToLiveUpdated
    target = PersonAccessTarget()
