"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonTimeToLiveUpdated
    target = PersonTarget()
