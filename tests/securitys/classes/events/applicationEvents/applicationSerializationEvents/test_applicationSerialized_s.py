"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationSerializationEvents.applicationSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationSerialized
    target = ApplicationTarget()
