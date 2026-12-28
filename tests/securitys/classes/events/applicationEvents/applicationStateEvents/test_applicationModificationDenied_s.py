"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationModificationDenied
    target = ApplicationTarget()
