"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationAccessEvents.applicationAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationAccessEvent
    target = ApplicationTarget()
