"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationFilesChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationFilesChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationFilesChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationFilesChanged
    target = ApplicationTarget()
