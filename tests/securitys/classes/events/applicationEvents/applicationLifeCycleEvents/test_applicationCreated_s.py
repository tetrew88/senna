"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationCreated
    target = ApplicationTarget()
