"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationPriorityChanged
    target = ApplicationTarget()
