"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessInactiveError
    target = ExternalProcessTarget()
