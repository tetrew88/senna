"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessLockedError
    target = ExternalProcessTarget()
