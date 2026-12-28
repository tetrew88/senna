"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationActivated
    target = ApplicationTarget()
