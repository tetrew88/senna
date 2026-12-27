"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileIdentityUpdated
    target = BytesConfigFileTarget()
