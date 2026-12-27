"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientIdentityUpdated
    target = NetworkClientTarget()
