"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessError
    target = ProcessTarget()
