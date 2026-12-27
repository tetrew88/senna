"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerExtraDataUpdated
    target = NetworkServerTarget()
