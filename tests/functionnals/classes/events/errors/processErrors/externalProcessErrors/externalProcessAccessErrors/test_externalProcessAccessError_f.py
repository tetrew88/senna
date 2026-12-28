"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.externalProcessAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessAccessError
    target = ExternalProcessTarget()
