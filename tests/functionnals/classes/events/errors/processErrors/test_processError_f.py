"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessError
    target = ProcessTarget()
