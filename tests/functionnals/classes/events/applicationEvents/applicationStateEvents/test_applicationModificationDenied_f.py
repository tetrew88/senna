"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationModificationDenied
    target = ApplicationTarget()
