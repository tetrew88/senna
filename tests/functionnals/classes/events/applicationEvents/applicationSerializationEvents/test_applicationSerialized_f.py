"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationSerializationEvents.applicationSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationSerialized
    target = ApplicationTarget()
