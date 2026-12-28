"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessError
    target = ExternalProcessTarget()
