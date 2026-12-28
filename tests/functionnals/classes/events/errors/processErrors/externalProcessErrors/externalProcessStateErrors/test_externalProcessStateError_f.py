"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessStateError
    target = ExternalProcessTarget()
