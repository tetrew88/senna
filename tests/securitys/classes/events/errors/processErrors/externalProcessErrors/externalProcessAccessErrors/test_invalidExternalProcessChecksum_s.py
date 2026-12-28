"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.invalidExternalProcessChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidExternalProcessChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidExternalProcessChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidExternalProcessChecksum
    target = ExternalProcessTarget()
