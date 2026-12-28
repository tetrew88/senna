"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessAccessEvents.externalProcessChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessChecksumVerified
    target = ExternalProcessTarget()
