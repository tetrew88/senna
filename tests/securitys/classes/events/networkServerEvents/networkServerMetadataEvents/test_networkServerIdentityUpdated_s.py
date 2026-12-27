"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerIdentityUpdated
    target = NetworkServerTarget()
