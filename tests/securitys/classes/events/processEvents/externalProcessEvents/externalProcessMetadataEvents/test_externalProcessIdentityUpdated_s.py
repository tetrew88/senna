"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessIdentityUpdated
    target = ExternalProcessTarget()
