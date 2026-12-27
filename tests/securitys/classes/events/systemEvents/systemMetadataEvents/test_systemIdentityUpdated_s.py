"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemIdentityUpdated
    target = SystemTarget()
