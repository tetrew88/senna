"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationSerializationEvents.applicationDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationDeserialized
    target = ApplicationTarget()
