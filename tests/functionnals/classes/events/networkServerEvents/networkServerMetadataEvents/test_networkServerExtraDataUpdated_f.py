"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerExtraDataUpdated
    target = NetworkServerTarget()
