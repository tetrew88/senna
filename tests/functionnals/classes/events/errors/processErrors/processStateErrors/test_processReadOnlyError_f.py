"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessReadOnlyError
    target = ProcessTarget()
