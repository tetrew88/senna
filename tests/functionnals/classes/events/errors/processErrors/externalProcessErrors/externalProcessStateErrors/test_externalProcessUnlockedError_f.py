"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessUnlockedError
    target = ExternalProcessTarget()
