"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessAccessEvents.externalProcessChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessChecksumVerified
    target = ExternalProcessTarget()
