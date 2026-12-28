"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessReadOnlyError
    target = ExternalProcessTarget()
