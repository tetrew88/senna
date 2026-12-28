"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.failedGetExternalProcessInformations import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetExternalProcessInformations_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetExternalProcessInformations

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedGetExternalProcessInformations
    target = ExternalProcessTarget()
