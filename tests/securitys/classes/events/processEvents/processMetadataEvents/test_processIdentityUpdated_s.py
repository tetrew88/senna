"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessIdentityUpdated
    target = ProcessTarget()
