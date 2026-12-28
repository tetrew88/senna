"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationTimeToLiveUpdated
    target = ApplicationTarget()
