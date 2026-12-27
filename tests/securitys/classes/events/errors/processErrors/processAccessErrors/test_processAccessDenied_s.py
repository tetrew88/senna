"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.processAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_processAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessAccessDenied
    target = ProcessTarget()
