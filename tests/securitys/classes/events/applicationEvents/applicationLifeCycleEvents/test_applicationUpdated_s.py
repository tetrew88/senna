"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationUpdated
    target = ApplicationTarget()
