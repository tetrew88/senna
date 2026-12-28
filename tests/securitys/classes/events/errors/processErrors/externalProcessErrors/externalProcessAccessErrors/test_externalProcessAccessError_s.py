"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.externalProcessAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessAccessError
    target = ExternalProcessTarget()
