"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationCreated
    target = ApplicationTarget()
