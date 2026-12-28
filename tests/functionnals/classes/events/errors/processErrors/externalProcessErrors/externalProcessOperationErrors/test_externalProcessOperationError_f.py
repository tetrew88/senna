"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessOperationError
    target = ExternalProcessTarget()
