"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerDescriptionUpdated
    target = NetworkServerTarget()
