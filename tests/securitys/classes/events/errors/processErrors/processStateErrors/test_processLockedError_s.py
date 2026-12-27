"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessLockedError
    target = ProcessTarget()
