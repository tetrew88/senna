"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessActiveError
    target = ExternalProcessTarget()
