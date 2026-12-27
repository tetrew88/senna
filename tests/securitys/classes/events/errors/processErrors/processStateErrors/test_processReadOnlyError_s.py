"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessReadOnlyError
    target = ProcessTarget()
