"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileSourceNameUpdated
    target = BytesConfigFileTarget()
