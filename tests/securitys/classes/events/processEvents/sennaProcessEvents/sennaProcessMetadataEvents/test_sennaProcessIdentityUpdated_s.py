"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessIdentityUpdated
    target = SennaProcessTarget()
