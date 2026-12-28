"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationTimeToLiveUpdated
    target = ApplicationTarget()
