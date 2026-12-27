"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerIdentityUpdated
    target = NetworkServerTarget()
