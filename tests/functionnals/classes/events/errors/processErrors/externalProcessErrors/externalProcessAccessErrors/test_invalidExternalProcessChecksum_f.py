"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.invalidExternalProcessChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidExternalProcessChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidExternalProcessChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidExternalProcessChecksum
    target = ExternalProcessTarget()
