"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationFilesChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationFilesChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationFilesChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationFilesChanged
    target = ApplicationTarget()
