"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationUpdated
    target = ApplicationTarget()
