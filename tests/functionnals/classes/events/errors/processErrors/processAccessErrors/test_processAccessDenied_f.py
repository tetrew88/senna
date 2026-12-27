"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.processAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_processAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessAccessDenied
    target = ProcessTarget()
