"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationSerializationEvents.applicationDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationDeserialized
    target = ApplicationTarget()
