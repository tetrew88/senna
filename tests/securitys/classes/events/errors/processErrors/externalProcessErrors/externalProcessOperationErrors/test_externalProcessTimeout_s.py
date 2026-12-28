"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessTimeout import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessTimeout_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessTimeout

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessTimeout
    target = ExternalProcessTarget()
